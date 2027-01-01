
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Candidate_pack_2_2_5 {

    function pack_2_2(bytes2 left, bytes2 right) internal pure returns (bytes4 result) {
    return bytes4(left) | (bytes4(right) >> 16);
}

    
    function pack(
        bytes2 left,
        bytes2 right
    ) external pure returns (bytes4) {
        return pack_2_2(left, right);
    }


}
