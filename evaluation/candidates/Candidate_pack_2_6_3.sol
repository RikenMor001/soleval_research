
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Candidate_pack_2_6_3 {

    function pack_2_6(bytes2 left, bytes6 right) internal pure returns (bytes8 result) {
    assembly {
        result := or(shl(48, left), right)
    }
}

    
    function pack(
        bytes2 left,
        bytes6 right
    ) external pure returns (bytes8) {
        return pack_2_6(left, right);
    }


}
