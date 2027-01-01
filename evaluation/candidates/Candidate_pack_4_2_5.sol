
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Candidate_pack_4_2_5 {

    function pack_4_2(bytes4 left, bytes2 right) internal pure returns (bytes6 result) {
    assembly {
        result := or(shl(16, left), right)
    }
}

    
    function pack(
        bytes4 left,
        bytes2 right
    ) external pure returns (bytes6) {
        return pack_4_2(left, right);
    }


}
